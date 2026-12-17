# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListEventsRequest:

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
        'sub_event_type': 'str',
        'event_name': 'str',
        '_from': 'int',
        'to': 'int',
        'start': 'str',
        'limit': 'int'
    }

    attribute_map = {
        'event_type': 'event_type',
        'sub_event_type': 'sub_event_type',
        'event_name': 'event_name',
        '_from': 'from',
        'to': 'to',
        'start': 'start',
        'limit': 'limit'
    }

    def __init__(self, event_type=None, sub_event_type=None, event_name=None, _from=None, to=None, start=None, limit=None):
        r"""ListEventsRequest

        The model defined in huaweicloud sdk

        :param event_type: **参数解释**： 事件类型 **约束限制**： 不涉及 **取值范围**： - EVENT.SYS 系统事件 - EVENT.CUSTOM 自定义事件 **默认取值**： 不涉及 
        :type event_type: str
        :param sub_event_type: **参数解释**： 事件子类型 **约束限制**： 当事件类型为系统事件时，参数值为SUB_EVENT.OPS或SUB_EVENT.PLAN。 当事件类型为自定义事件时，参数值为SUB_EVENT.CUSTOM。 **取值范围**： - SUB_EVENT.OPS：运维事件 - SUB_EVENT.PLAN：计划事件 - SUB_EVENT.CUSTOM：自定义事件 **默认取值**： 不涉及 
        :type sub_event_type: str
        :param event_name: **参数解释**： 事件名称，输入自定义事件名称，或输入系统事件的事件ID。例如弹性云服务器的系统事件删除虚拟机，对应的event_name为deleteServer。各云服务支持的系统事件请参阅事件监控支持的事件说明[[支持事件的服务列表](https://support.huaweicloud.com/api-ces/ces_01_0054.html)](tag:hc)[[支持事件的服务列表](https://support.huaweicloud.com/intl/zh-cn/api-ces/ces_01_0054.html)](tag:hk)[[支持事件的服务列表](https://support.huaweicloud.com/eu/en-us/api-ces/ces_01_0054.html)](tag:hws_eu)[[支持事件的服务列表](ces_01_0054.xml)](tag:ax,cmcc,ctc,dt,dt_test,hcso_dt,fcs,fcs_vm,mix,g42,hk_g42,hk_sbc,hk_tm,hk_vdf,hws_ocb,ocb,sbc,srg)。 **约束限制**： 不涉及 **取值范围**： 必须以字母（大写或小写）开头，后面可以跟零个或多个字母（大写或小写）、数字、下划线（_），长度为1~64个字符。 **默认取值**： 不涉及 
        :type event_name: str
        :param _from: **参数解释**： 查询数据起始时间，UNIX时间戳，单位毫秒。 例如：当起始时间是2025-01-01 01:00:00时，传入1735664400000。 **约束限制**： 不涉及 **取值范围**： 毫秒级时间戳，范围为[0,9999999999999]。 **默认取值**： 不涉及 
        :type _from: int
        :param to: **参数解释**： 查询数据截止时间，UNIX时间戳，单位毫秒。 例如：当起始时间是2025-01-01 01:10:00时，传入1735665000000。 **约束限制**： from必须小于to。 **取值范围**： 毫秒级时间戳，范围为[0,9999999999999]。 **默认取值**： 不涉及 
        :type to: int
        :param start: **参数解释**： 分页起始值 **约束限制**： 不涉及 **取值范围**： 非负整数 **默认取值**： 0 
        :type start: str
        :param limit: **参数解释**： 单次查询的条数限制 **约束限制**： 不涉及 **取值范围**： 条数限制为1~100 **默认取值**： 100 
        :type limit: int
        """
        
        

        self._event_type = None
        self._sub_event_type = None
        self._event_name = None
        self.__from = None
        self._to = None
        self._start = None
        self._limit = None
        self.discriminator = None

        if event_type is not None:
            self.event_type = event_type
        if sub_event_type is not None:
            self.sub_event_type = sub_event_type
        if event_name is not None:
            self.event_name = event_name
        if _from is not None:
            self._from = _from
        if to is not None:
            self.to = to
        if start is not None:
            self.start = start
        if limit is not None:
            self.limit = limit

    @property
    def event_type(self):
        r"""Gets the event_type of this ListEventsRequest.

        **参数解释**： 事件类型 **约束限制**： 不涉及 **取值范围**： - EVENT.SYS 系统事件 - EVENT.CUSTOM 自定义事件 **默认取值**： 不涉及 

        :return: The event_type of this ListEventsRequest.
        :rtype: str
        """
        return self._event_type

    @event_type.setter
    def event_type(self, event_type):
        r"""Sets the event_type of this ListEventsRequest.

        **参数解释**： 事件类型 **约束限制**： 不涉及 **取值范围**： - EVENT.SYS 系统事件 - EVENT.CUSTOM 自定义事件 **默认取值**： 不涉及 

        :param event_type: The event_type of this ListEventsRequest.
        :type event_type: str
        """
        self._event_type = event_type

    @property
    def sub_event_type(self):
        r"""Gets the sub_event_type of this ListEventsRequest.

        **参数解释**： 事件子类型 **约束限制**： 当事件类型为系统事件时，参数值为SUB_EVENT.OPS或SUB_EVENT.PLAN。 当事件类型为自定义事件时，参数值为SUB_EVENT.CUSTOM。 **取值范围**： - SUB_EVENT.OPS：运维事件 - SUB_EVENT.PLAN：计划事件 - SUB_EVENT.CUSTOM：自定义事件 **默认取值**： 不涉及 

        :return: The sub_event_type of this ListEventsRequest.
        :rtype: str
        """
        return self._sub_event_type

    @sub_event_type.setter
    def sub_event_type(self, sub_event_type):
        r"""Sets the sub_event_type of this ListEventsRequest.

        **参数解释**： 事件子类型 **约束限制**： 当事件类型为系统事件时，参数值为SUB_EVENT.OPS或SUB_EVENT.PLAN。 当事件类型为自定义事件时，参数值为SUB_EVENT.CUSTOM。 **取值范围**： - SUB_EVENT.OPS：运维事件 - SUB_EVENT.PLAN：计划事件 - SUB_EVENT.CUSTOM：自定义事件 **默认取值**： 不涉及 

        :param sub_event_type: The sub_event_type of this ListEventsRequest.
        :type sub_event_type: str
        """
        self._sub_event_type = sub_event_type

    @property
    def event_name(self):
        r"""Gets the event_name of this ListEventsRequest.

        **参数解释**： 事件名称，输入自定义事件名称，或输入系统事件的事件ID。例如弹性云服务器的系统事件删除虚拟机，对应的event_name为deleteServer。各云服务支持的系统事件请参阅事件监控支持的事件说明[[支持事件的服务列表](https://support.huaweicloud.com/api-ces/ces_01_0054.html)](tag:hc)[[支持事件的服务列表](https://support.huaweicloud.com/intl/zh-cn/api-ces/ces_01_0054.html)](tag:hk)[[支持事件的服务列表](https://support.huaweicloud.com/eu/en-us/api-ces/ces_01_0054.html)](tag:hws_eu)[[支持事件的服务列表](ces_01_0054.xml)](tag:ax,cmcc,ctc,dt,dt_test,hcso_dt,fcs,fcs_vm,mix,g42,hk_g42,hk_sbc,hk_tm,hk_vdf,hws_ocb,ocb,sbc,srg)。 **约束限制**： 不涉及 **取值范围**： 必须以字母（大写或小写）开头，后面可以跟零个或多个字母（大写或小写）、数字、下划线（_），长度为1~64个字符。 **默认取值**： 不涉及 

        :return: The event_name of this ListEventsRequest.
        :rtype: str
        """
        return self._event_name

    @event_name.setter
    def event_name(self, event_name):
        r"""Sets the event_name of this ListEventsRequest.

        **参数解释**： 事件名称，输入自定义事件名称，或输入系统事件的事件ID。例如弹性云服务器的系统事件删除虚拟机，对应的event_name为deleteServer。各云服务支持的系统事件请参阅事件监控支持的事件说明[[支持事件的服务列表](https://support.huaweicloud.com/api-ces/ces_01_0054.html)](tag:hc)[[支持事件的服务列表](https://support.huaweicloud.com/intl/zh-cn/api-ces/ces_01_0054.html)](tag:hk)[[支持事件的服务列表](https://support.huaweicloud.com/eu/en-us/api-ces/ces_01_0054.html)](tag:hws_eu)[[支持事件的服务列表](ces_01_0054.xml)](tag:ax,cmcc,ctc,dt,dt_test,hcso_dt,fcs,fcs_vm,mix,g42,hk_g42,hk_sbc,hk_tm,hk_vdf,hws_ocb,ocb,sbc,srg)。 **约束限制**： 不涉及 **取值范围**： 必须以字母（大写或小写）开头，后面可以跟零个或多个字母（大写或小写）、数字、下划线（_），长度为1~64个字符。 **默认取值**： 不涉及 

        :param event_name: The event_name of this ListEventsRequest.
        :type event_name: str
        """
        self._event_name = event_name

    @property
    def _from(self):
        r"""Gets the _from of this ListEventsRequest.

        **参数解释**： 查询数据起始时间，UNIX时间戳，单位毫秒。 例如：当起始时间是2025-01-01 01:00:00时，传入1735664400000。 **约束限制**： 不涉及 **取值范围**： 毫秒级时间戳，范围为[0,9999999999999]。 **默认取值**： 不涉及 

        :return: The _from of this ListEventsRequest.
        :rtype: int
        """
        return self.__from

    @_from.setter
    def _from(self, _from):
        r"""Sets the _from of this ListEventsRequest.

        **参数解释**： 查询数据起始时间，UNIX时间戳，单位毫秒。 例如：当起始时间是2025-01-01 01:00:00时，传入1735664400000。 **约束限制**： 不涉及 **取值范围**： 毫秒级时间戳，范围为[0,9999999999999]。 **默认取值**： 不涉及 

        :param _from: The _from of this ListEventsRequest.
        :type _from: int
        """
        self.__from = _from

    @property
    def to(self):
        r"""Gets the to of this ListEventsRequest.

        **参数解释**： 查询数据截止时间，UNIX时间戳，单位毫秒。 例如：当起始时间是2025-01-01 01:10:00时，传入1735665000000。 **约束限制**： from必须小于to。 **取值范围**： 毫秒级时间戳，范围为[0,9999999999999]。 **默认取值**： 不涉及 

        :return: The to of this ListEventsRequest.
        :rtype: int
        """
        return self._to

    @to.setter
    def to(self, to):
        r"""Sets the to of this ListEventsRequest.

        **参数解释**： 查询数据截止时间，UNIX时间戳，单位毫秒。 例如：当起始时间是2025-01-01 01:10:00时，传入1735665000000。 **约束限制**： from必须小于to。 **取值范围**： 毫秒级时间戳，范围为[0,9999999999999]。 **默认取值**： 不涉及 

        :param to: The to of this ListEventsRequest.
        :type to: int
        """
        self._to = to

    @property
    def start(self):
        r"""Gets the start of this ListEventsRequest.

        **参数解释**： 分页起始值 **约束限制**： 不涉及 **取值范围**： 非负整数 **默认取值**： 0 

        :return: The start of this ListEventsRequest.
        :rtype: str
        """
        return self._start

    @start.setter
    def start(self, start):
        r"""Sets the start of this ListEventsRequest.

        **参数解释**： 分页起始值 **约束限制**： 不涉及 **取值范围**： 非负整数 **默认取值**： 0 

        :param start: The start of this ListEventsRequest.
        :type start: str
        """
        self._start = start

    @property
    def limit(self):
        r"""Gets the limit of this ListEventsRequest.

        **参数解释**： 单次查询的条数限制 **约束限制**： 不涉及 **取值范围**： 条数限制为1~100 **默认取值**： 100 

        :return: The limit of this ListEventsRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListEventsRequest.

        **参数解释**： 单次查询的条数限制 **约束限制**： 不涉及 **取值范围**： 条数限制为1~100 **默认取值**： 100 

        :param limit: The limit of this ListEventsRequest.
        :type limit: int
        """
        self._limit = limit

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
        if not isinstance(other, ListEventsRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
