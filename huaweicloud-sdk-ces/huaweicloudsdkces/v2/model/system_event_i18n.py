# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class SystemEventI18n:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'event_type': 'str',
        'event_name': 'str',
        'namespace': 'str'
    }

    attribute_map = {
        'event_type': 'event_type',
        'event_name': 'event_name',
        'namespace': 'namespace'
    }

    def __init__(self, event_type=None, event_name=None, namespace=None):
        r"""SystemEventI18n

        The model defined in huaweicloud sdk

        :param event_type: **参数解释**： 事件类别的国际化显示文本。 **取值范围**： 字符串类型，长度为1-128个字符。 
        :type event_type: str
        :param event_name: **参数解释**： 事件名称的中文显示文本。 **取值范围**： 字符串类型，长度为1-128个字符。 
        :type event_name: str
        :param namespace: **参数解释**： 云服务命名空间的国际化显示文本。 **取值范围**： 字符串类型，长度为1-128个字符。 
        :type namespace: str
        """
        
        

        self._event_type = None
        self._event_name = None
        self._namespace = None
        self.discriminator = None

        if event_type is not None:
            self.event_type = event_type
        if event_name is not None:
            self.event_name = event_name
        if namespace is not None:
            self.namespace = namespace

    @property
    def event_type(self):
        r"""Gets the event_type of this SystemEventI18n.

        **参数解释**： 事件类别的国际化显示文本。 **取值范围**： 字符串类型，长度为1-128个字符。 

        :return: The event_type of this SystemEventI18n.
        :rtype: str
        """
        return self._event_type

    @event_type.setter
    def event_type(self, event_type):
        r"""Sets the event_type of this SystemEventI18n.

        **参数解释**： 事件类别的国际化显示文本。 **取值范围**： 字符串类型，长度为1-128个字符。 

        :param event_type: The event_type of this SystemEventI18n.
        :type event_type: str
        """
        self._event_type = event_type

    @property
    def event_name(self):
        r"""Gets the event_name of this SystemEventI18n.

        **参数解释**： 事件名称的中文显示文本。 **取值范围**： 字符串类型，长度为1-128个字符。 

        :return: The event_name of this SystemEventI18n.
        :rtype: str
        """
        return self._event_name

    @event_name.setter
    def event_name(self, event_name):
        r"""Sets the event_name of this SystemEventI18n.

        **参数解释**： 事件名称的中文显示文本。 **取值范围**： 字符串类型，长度为1-128个字符。 

        :param event_name: The event_name of this SystemEventI18n.
        :type event_name: str
        """
        self._event_name = event_name

    @property
    def namespace(self):
        r"""Gets the namespace of this SystemEventI18n.

        **参数解释**： 云服务命名空间的国际化显示文本。 **取值范围**： 字符串类型，长度为1-128个字符。 

        :return: The namespace of this SystemEventI18n.
        :rtype: str
        """
        return self._namespace

    @namespace.setter
    def namespace(self, namespace):
        r"""Sets the namespace of this SystemEventI18n.

        **参数解释**： 云服务命名空间的国际化显示文本。 **取值范围**： 字符串类型，长度为1-128个字符。 

        :param namespace: The namespace of this SystemEventI18n.
        :type namespace: str
        """
        self._namespace = namespace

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
        if not isinstance(other, SystemEventI18n):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
