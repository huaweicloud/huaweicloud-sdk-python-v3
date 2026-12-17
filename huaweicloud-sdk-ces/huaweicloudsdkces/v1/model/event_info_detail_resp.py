# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class EventInfoDetailResp:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'event_name': 'str',
        'event_source': 'str',
        'time': 'int',
        'detail': 'ShowEventItemDetailResp',
        'event_id': 'str'
    }

    attribute_map = {
        'event_name': 'event_name',
        'event_source': 'event_source',
        'time': 'time',
        'detail': 'detail',
        'event_id': 'event_id'
    }

    def __init__(self, event_name=None, event_source=None, time=None, detail=None, event_id=None):
        r"""EventInfoDetailResp

        The model defined in huaweicloud sdk

        :param event_name: **参数解释**： 事件名称。 **取值范围**： 必须以字母开头，只能包含0-9/a-z/A-Z/_，长度为1~64个字符。 
        :type event_name: str
        :param event_source: **参数解释**： 事件来源。 **取值范围**： 格式为service.item，如SYS.ECS（弹性云服务器）。service和item必须是字符串，必须以字母开头，只能包含0-9/a-z/A-Z/_，长度为3~32个字符。 
        :type event_source: str
        :param time: **参数解释**： 事件发生时间。UNIX时间戳，单位毫秒。 **取值范围**： 因为客户端到服务器端有延时，因此插入数据的时间戳应该在[当前时间-1小时+20秒,当前时间+10分钟-20秒]区间内，保证到达服务器时不会因为传输时延造成数据不能插入数据库。 
        :type time: int
        :param detail: 
        :type detail: :class:`huaweicloudsdkces.v1.ShowEventItemDetailResp`
        :param event_id: **参数解释**： 事件ID。 **取值范围**： 不涉及 
        :type event_id: str
        """
        
        

        self._event_name = None
        self._event_source = None
        self._time = None
        self._detail = None
        self._event_id = None
        self.discriminator = None

        self.event_name = event_name
        self.event_source = event_source
        self.time = time
        self.detail = detail
        if event_id is not None:
            self.event_id = event_id

    @property
    def event_name(self):
        r"""Gets the event_name of this EventInfoDetailResp.

        **参数解释**： 事件名称。 **取值范围**： 必须以字母开头，只能包含0-9/a-z/A-Z/_，长度为1~64个字符。 

        :return: The event_name of this EventInfoDetailResp.
        :rtype: str
        """
        return self._event_name

    @event_name.setter
    def event_name(self, event_name):
        r"""Sets the event_name of this EventInfoDetailResp.

        **参数解释**： 事件名称。 **取值范围**： 必须以字母开头，只能包含0-9/a-z/A-Z/_，长度为1~64个字符。 

        :param event_name: The event_name of this EventInfoDetailResp.
        :type event_name: str
        """
        self._event_name = event_name

    @property
    def event_source(self):
        r"""Gets the event_source of this EventInfoDetailResp.

        **参数解释**： 事件来源。 **取值范围**： 格式为service.item，如SYS.ECS（弹性云服务器）。service和item必须是字符串，必须以字母开头，只能包含0-9/a-z/A-Z/_，长度为3~32个字符。 

        :return: The event_source of this EventInfoDetailResp.
        :rtype: str
        """
        return self._event_source

    @event_source.setter
    def event_source(self, event_source):
        r"""Sets the event_source of this EventInfoDetailResp.

        **参数解释**： 事件来源。 **取值范围**： 格式为service.item，如SYS.ECS（弹性云服务器）。service和item必须是字符串，必须以字母开头，只能包含0-9/a-z/A-Z/_，长度为3~32个字符。 

        :param event_source: The event_source of this EventInfoDetailResp.
        :type event_source: str
        """
        self._event_source = event_source

    @property
    def time(self):
        r"""Gets the time of this EventInfoDetailResp.

        **参数解释**： 事件发生时间。UNIX时间戳，单位毫秒。 **取值范围**： 因为客户端到服务器端有延时，因此插入数据的时间戳应该在[当前时间-1小时+20秒,当前时间+10分钟-20秒]区间内，保证到达服务器时不会因为传输时延造成数据不能插入数据库。 

        :return: The time of this EventInfoDetailResp.
        :rtype: int
        """
        return self._time

    @time.setter
    def time(self, time):
        r"""Sets the time of this EventInfoDetailResp.

        **参数解释**： 事件发生时间。UNIX时间戳，单位毫秒。 **取值范围**： 因为客户端到服务器端有延时，因此插入数据的时间戳应该在[当前时间-1小时+20秒,当前时间+10分钟-20秒]区间内，保证到达服务器时不会因为传输时延造成数据不能插入数据库。 

        :param time: The time of this EventInfoDetailResp.
        :type time: int
        """
        self._time = time

    @property
    def detail(self):
        r"""Gets the detail of this EventInfoDetailResp.

        :return: The detail of this EventInfoDetailResp.
        :rtype: :class:`huaweicloudsdkces.v1.ShowEventItemDetailResp`
        """
        return self._detail

    @detail.setter
    def detail(self, detail):
        r"""Sets the detail of this EventInfoDetailResp.

        :param detail: The detail of this EventInfoDetailResp.
        :type detail: :class:`huaweicloudsdkces.v1.ShowEventItemDetailResp`
        """
        self._detail = detail

    @property
    def event_id(self):
        r"""Gets the event_id of this EventInfoDetailResp.

        **参数解释**： 事件ID。 **取值范围**： 不涉及 

        :return: The event_id of this EventInfoDetailResp.
        :rtype: str
        """
        return self._event_id

    @event_id.setter
    def event_id(self, event_id):
        r"""Sets the event_id of this EventInfoDetailResp.

        **参数解释**： 事件ID。 **取值范围**： 不涉及 

        :param event_id: The event_id of this EventInfoDetailResp.
        :type event_id: str
        """
        self._event_id = event_id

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
        if not isinstance(other, EventInfoDetailResp):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
