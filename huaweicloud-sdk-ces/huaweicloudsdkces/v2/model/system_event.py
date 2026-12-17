# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class SystemEvent:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'namespace': 'str',
        'event_name': 'str',
        'event_type': 'str',
        'i18n': 'SystemEventI18n'
    }

    attribute_map = {
        'namespace': 'namespace',
        'event_name': 'event_name',
        'event_type': 'event_type',
        'i18n': 'i18n'
    }

    def __init__(self, namespace=None, event_name=None, event_type=None, i18n=None):
        r"""SystemEvent

        The model defined in huaweicloud sdk

        :param namespace: **参数解释**： 事件所属的命名空间，用于标识云服务类型。 **取值范围**： 字符串类型，长度为3-32个字符。 
        :type namespace: str
        :param event_name: **参数解释**： 事件的名称，标识具体的事件类型。 **取值范围**： 字符串类型，长度为1-128个字符。 
        :type event_name: str
        :param event_type: **参数解释**： 事件的类别，系统事件。 **取值范围**： - EVENT.SYS：系统事件 
        :type event_type: str
        :param i18n: 
        :type i18n: :class:`huaweicloudsdkces.v2.SystemEventI18n`
        """
        
        

        self._namespace = None
        self._event_name = None
        self._event_type = None
        self._i18n = None
        self.discriminator = None

        if namespace is not None:
            self.namespace = namespace
        if event_name is not None:
            self.event_name = event_name
        if event_type is not None:
            self.event_type = event_type
        if i18n is not None:
            self.i18n = i18n

    @property
    def namespace(self):
        r"""Gets the namespace of this SystemEvent.

        **参数解释**： 事件所属的命名空间，用于标识云服务类型。 **取值范围**： 字符串类型，长度为3-32个字符。 

        :return: The namespace of this SystemEvent.
        :rtype: str
        """
        return self._namespace

    @namespace.setter
    def namespace(self, namespace):
        r"""Sets the namespace of this SystemEvent.

        **参数解释**： 事件所属的命名空间，用于标识云服务类型。 **取值范围**： 字符串类型，长度为3-32个字符。 

        :param namespace: The namespace of this SystemEvent.
        :type namespace: str
        """
        self._namespace = namespace

    @property
    def event_name(self):
        r"""Gets the event_name of this SystemEvent.

        **参数解释**： 事件的名称，标识具体的事件类型。 **取值范围**： 字符串类型，长度为1-128个字符。 

        :return: The event_name of this SystemEvent.
        :rtype: str
        """
        return self._event_name

    @event_name.setter
    def event_name(self, event_name):
        r"""Sets the event_name of this SystemEvent.

        **参数解释**： 事件的名称，标识具体的事件类型。 **取值范围**： 字符串类型，长度为1-128个字符。 

        :param event_name: The event_name of this SystemEvent.
        :type event_name: str
        """
        self._event_name = event_name

    @property
    def event_type(self):
        r"""Gets the event_type of this SystemEvent.

        **参数解释**： 事件的类别，系统事件。 **取值范围**： - EVENT.SYS：系统事件 

        :return: The event_type of this SystemEvent.
        :rtype: str
        """
        return self._event_type

    @event_type.setter
    def event_type(self, event_type):
        r"""Sets the event_type of this SystemEvent.

        **参数解释**： 事件的类别，系统事件。 **取值范围**： - EVENT.SYS：系统事件 

        :param event_type: The event_type of this SystemEvent.
        :type event_type: str
        """
        self._event_type = event_type

    @property
    def i18n(self):
        r"""Gets the i18n of this SystemEvent.

        :return: The i18n of this SystemEvent.
        :rtype: :class:`huaweicloudsdkces.v2.SystemEventI18n`
        """
        return self._i18n

    @i18n.setter
    def i18n(self, i18n):
        r"""Sets the i18n of this SystemEvent.

        :param i18n: The i18n of this SystemEvent.
        :type i18n: :class:`huaweicloudsdkces.v2.SystemEventI18n`
        """
        self._i18n = i18n

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, SystemEvent):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
