# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class AlarmHistoryItemV2:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'record_id': 'str',
        'alarm_id': 'str',
        'name': 'str',
        'status': 'str',
        'level': 'int',
        'type': 'str',
        'action_enabled': 'bool',
        'begin_time': 'datetime',
        'end_time': 'datetime',
        'first_alarm_time': 'datetime',
        'last_alarm_time': 'datetime',
        'alarm_recovery_time': 'datetime',
        'metric': 'AlarmHistoryItemV2Metric',
        'condition': 'AlarmHistoryItemV2Condition',
        'additional_info': 'AdditionalInfo',
        'alarm_actions': 'list[AlarmHistoryItemV2AlarmActions]',
        'ok_actions': 'list[AlarmHistoryItemV2OkActions]',
        'data_points': 'list[DataPointInfo]',
        'mask_status': 'str'
    }

    attribute_map = {
        'record_id': 'record_id',
        'alarm_id': 'alarm_id',
        'name': 'name',
        'status': 'status',
        'level': 'level',
        'type': 'type',
        'action_enabled': 'action_enabled',
        'begin_time': 'begin_time',
        'end_time': 'end_time',
        'first_alarm_time': 'first_alarm_time',
        'last_alarm_time': 'last_alarm_time',
        'alarm_recovery_time': 'alarm_recovery_time',
        'metric': 'metric',
        'condition': 'condition',
        'additional_info': 'additional_info',
        'alarm_actions': 'alarm_actions',
        'ok_actions': 'ok_actions',
        'data_points': 'data_points',
        'mask_status': 'mask_status'
    }

    def __init__(self, record_id=None, alarm_id=None, name=None, status=None, level=None, type=None, action_enabled=None, begin_time=None, end_time=None, first_alarm_time=None, last_alarm_time=None, alarm_recovery_time=None, metric=None, condition=None, additional_info=None, alarm_actions=None, ok_actions=None, data_points=None, mask_status=None):
        r"""AlarmHistoryItemV2

        The model defined in huaweicloud sdk

        :param record_id: **参数解释**： 告警流水号。优化告警流水号生成规则，由ah1655717086704DEnBrJ999更改为ah260110T172316SmCFRcx7X。 **取值范围**： 以ah开头，后跟22位由字母或数字组成的字符串，字符串长度为24。 
        :type record_id: str
        :param alarm_id: **参数解释**： 告警规则ID。 **取值范围**： 以al开头，后跟22位的字母或数字。 
        :type alarm_id: str
        :param name: **参数解释**： 告警规则名称。 **取值范围**： 只能包含0-9/a-z/A-Z/_/-或汉字，长度为1到128个字符。 
        :type name: str
        :param status: **参数解释**： 告警规则状态 **取值范围**： - ok：已解决 - alarm：告警中 - invalid：已失效 - insufficient_data: 数据不足 - ok_manual: 已解决（手动） 
        :type status: str
        :param level: **参数解释**： 告警记录的告警级别。 **取值范围**： - 1：紧急 - 2：重要 - 3：次要 - 4：提示 
        :type level: int
        :param type: **参数解释**： 告警规则类型。 **取值范围**： - ALL_INSTANCE：全部资源指标告警 - RESOURCE_GROUP：资源分组指标告警 - MULTI_INSTANCE：指定资源指标告警 - EVENT.SYS：系统事件告警 - EVENT.CUSTOM：自定义事件告警 - DNSHealthCheck：健康检查告警 
        :type type: str
        :param action_enabled: **参数解释**： 是否发送通知 **取值范围**： - true：发送通知 - false：不发送通知 
        :type action_enabled: bool
        :param begin_time: **参数解释**： 产生时间，UTC时间 **取值范围**： 不涉及。 
        :type begin_time: datetime
        :param end_time: **参数解释**： 结束时间，UTC时间 **取值范围**： 不涉及。 
        :type end_time: datetime
        :param first_alarm_time: **参数解释**： 第一次告警时间，UTC时间 **取值范围**： 不涉及。 
        :type first_alarm_time: datetime
        :param last_alarm_time: **参数解释**： 最后一次告警时间，UTC时间。 **取值范围**： 不涉及。 
        :type last_alarm_time: datetime
        :param alarm_recovery_time: **参数解释**： 告警恢复时间，UTC时间。 **取值范围**： 不涉及。 
        :type alarm_recovery_time: datetime
        :param metric: 
        :type metric: :class:`huaweicloudsdkces.v2.AlarmHistoryItemV2Metric`
        :param condition: 
        :type condition: :class:`huaweicloudsdkces.v2.AlarmHistoryItemV2Condition`
        :param additional_info: 
        :type additional_info: :class:`huaweicloudsdkces.v2.AdditionalInfo`
        :param alarm_actions: **参数解释**： 告警触发时，联系组/主题订阅的信息。结构如下： {     \&quot;type\&quot;: \&quot;notification\&quot;,     \&quot;notification_list\&quot;: [         \&quot;urn:smn:southchina:68438a86d98e427e907e0097b7e35d47:sd\&quot;     ] } 
        :type alarm_actions: list[:class:`huaweicloudsdkces.v2.AlarmHistoryItemV2AlarmActions`]
        :param ok_actions: **参数解释**： 告警恢复时，联系组/主题订阅的信息。结构如下： {     \&quot;type\&quot;: \&quot;notification\&quot;,     \&quot;notification_list\&quot;: [         \&quot;urn:smn:southchina:68438a86d98e427e907e0097b7e35d47:sd\&quot;     ] } 
        :type ok_actions: list[:class:`huaweicloudsdkces.v2.AlarmHistoryItemV2OkActions`]
        :param data_points: **参数解释**： 计算出该条告警记录的资源监控数据上报时间和监控数值。 
        :type data_points: list[:class:`huaweicloudsdkces.v2.DataPointInfo`]
        :param mask_status: **参数解释**： 告警屏蔽状态。 **取值范围**： - MASKED：已屏蔽 - UN_MASKED：未屏蔽 
        :type mask_status: str
        """
        
        

        self._record_id = None
        self._alarm_id = None
        self._name = None
        self._status = None
        self._level = None
        self._type = None
        self._action_enabled = None
        self._begin_time = None
        self._end_time = None
        self._first_alarm_time = None
        self._last_alarm_time = None
        self._alarm_recovery_time = None
        self._metric = None
        self._condition = None
        self._additional_info = None
        self._alarm_actions = None
        self._ok_actions = None
        self._data_points = None
        self._mask_status = None
        self.discriminator = None

        if record_id is not None:
            self.record_id = record_id
        if alarm_id is not None:
            self.alarm_id = alarm_id
        if name is not None:
            self.name = name
        if status is not None:
            self.status = status
        if level is not None:
            self.level = level
        if type is not None:
            self.type = type
        if action_enabled is not None:
            self.action_enabled = action_enabled
        if begin_time is not None:
            self.begin_time = begin_time
        if end_time is not None:
            self.end_time = end_time
        if first_alarm_time is not None:
            self.first_alarm_time = first_alarm_time
        if last_alarm_time is not None:
            self.last_alarm_time = last_alarm_time
        if alarm_recovery_time is not None:
            self.alarm_recovery_time = alarm_recovery_time
        if metric is not None:
            self.metric = metric
        if condition is not None:
            self.condition = condition
        if additional_info is not None:
            self.additional_info = additional_info
        if alarm_actions is not None:
            self.alarm_actions = alarm_actions
        if ok_actions is not None:
            self.ok_actions = ok_actions
        if data_points is not None:
            self.data_points = data_points
        if mask_status is not None:
            self.mask_status = mask_status

    @property
    def record_id(self):
        r"""Gets the record_id of this AlarmHistoryItemV2.

        **参数解释**： 告警流水号。优化告警流水号生成规则，由ah1655717086704DEnBrJ999更改为ah260110T172316SmCFRcx7X。 **取值范围**： 以ah开头，后跟22位由字母或数字组成的字符串，字符串长度为24。 

        :return: The record_id of this AlarmHistoryItemV2.
        :rtype: str
        """
        return self._record_id

    @record_id.setter
    def record_id(self, record_id):
        r"""Sets the record_id of this AlarmHistoryItemV2.

        **参数解释**： 告警流水号。优化告警流水号生成规则，由ah1655717086704DEnBrJ999更改为ah260110T172316SmCFRcx7X。 **取值范围**： 以ah开头，后跟22位由字母或数字组成的字符串，字符串长度为24。 

        :param record_id: The record_id of this AlarmHistoryItemV2.
        :type record_id: str
        """
        self._record_id = record_id

    @property
    def alarm_id(self):
        r"""Gets the alarm_id of this AlarmHistoryItemV2.

        **参数解释**： 告警规则ID。 **取值范围**： 以al开头，后跟22位的字母或数字。 

        :return: The alarm_id of this AlarmHistoryItemV2.
        :rtype: str
        """
        return self._alarm_id

    @alarm_id.setter
    def alarm_id(self, alarm_id):
        r"""Sets the alarm_id of this AlarmHistoryItemV2.

        **参数解释**： 告警规则ID。 **取值范围**： 以al开头，后跟22位的字母或数字。 

        :param alarm_id: The alarm_id of this AlarmHistoryItemV2.
        :type alarm_id: str
        """
        self._alarm_id = alarm_id

    @property
    def name(self):
        r"""Gets the name of this AlarmHistoryItemV2.

        **参数解释**： 告警规则名称。 **取值范围**： 只能包含0-9/a-z/A-Z/_/-或汉字，长度为1到128个字符。 

        :return: The name of this AlarmHistoryItemV2.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this AlarmHistoryItemV2.

        **参数解释**： 告警规则名称。 **取值范围**： 只能包含0-9/a-z/A-Z/_/-或汉字，长度为1到128个字符。 

        :param name: The name of this AlarmHistoryItemV2.
        :type name: str
        """
        self._name = name

    @property
    def status(self):
        r"""Gets the status of this AlarmHistoryItemV2.

        **参数解释**： 告警规则状态 **取值范围**： - ok：已解决 - alarm：告警中 - invalid：已失效 - insufficient_data: 数据不足 - ok_manual: 已解决（手动） 

        :return: The status of this AlarmHistoryItemV2.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this AlarmHistoryItemV2.

        **参数解释**： 告警规则状态 **取值范围**： - ok：已解决 - alarm：告警中 - invalid：已失效 - insufficient_data: 数据不足 - ok_manual: 已解决（手动） 

        :param status: The status of this AlarmHistoryItemV2.
        :type status: str
        """
        self._status = status

    @property
    def level(self):
        r"""Gets the level of this AlarmHistoryItemV2.

        **参数解释**： 告警记录的告警级别。 **取值范围**： - 1：紧急 - 2：重要 - 3：次要 - 4：提示 

        :return: The level of this AlarmHistoryItemV2.
        :rtype: int
        """
        return self._level

    @level.setter
    def level(self, level):
        r"""Sets the level of this AlarmHistoryItemV2.

        **参数解释**： 告警记录的告警级别。 **取值范围**： - 1：紧急 - 2：重要 - 3：次要 - 4：提示 

        :param level: The level of this AlarmHistoryItemV2.
        :type level: int
        """
        self._level = level

    @property
    def type(self):
        r"""Gets the type of this AlarmHistoryItemV2.

        **参数解释**： 告警规则类型。 **取值范围**： - ALL_INSTANCE：全部资源指标告警 - RESOURCE_GROUP：资源分组指标告警 - MULTI_INSTANCE：指定资源指标告警 - EVENT.SYS：系统事件告警 - EVENT.CUSTOM：自定义事件告警 - DNSHealthCheck：健康检查告警 

        :return: The type of this AlarmHistoryItemV2.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this AlarmHistoryItemV2.

        **参数解释**： 告警规则类型。 **取值范围**： - ALL_INSTANCE：全部资源指标告警 - RESOURCE_GROUP：资源分组指标告警 - MULTI_INSTANCE：指定资源指标告警 - EVENT.SYS：系统事件告警 - EVENT.CUSTOM：自定义事件告警 - DNSHealthCheck：健康检查告警 

        :param type: The type of this AlarmHistoryItemV2.
        :type type: str
        """
        self._type = type

    @property
    def action_enabled(self):
        r"""Gets the action_enabled of this AlarmHistoryItemV2.

        **参数解释**： 是否发送通知 **取值范围**： - true：发送通知 - false：不发送通知 

        :return: The action_enabled of this AlarmHistoryItemV2.
        :rtype: bool
        """
        return self._action_enabled

    @action_enabled.setter
    def action_enabled(self, action_enabled):
        r"""Sets the action_enabled of this AlarmHistoryItemV2.

        **参数解释**： 是否发送通知 **取值范围**： - true：发送通知 - false：不发送通知 

        :param action_enabled: The action_enabled of this AlarmHistoryItemV2.
        :type action_enabled: bool
        """
        self._action_enabled = action_enabled

    @property
    def begin_time(self):
        r"""Gets the begin_time of this AlarmHistoryItemV2.

        **参数解释**： 产生时间，UTC时间 **取值范围**： 不涉及。 

        :return: The begin_time of this AlarmHistoryItemV2.
        :rtype: datetime
        """
        return self._begin_time

    @begin_time.setter
    def begin_time(self, begin_time):
        r"""Sets the begin_time of this AlarmHistoryItemV2.

        **参数解释**： 产生时间，UTC时间 **取值范围**： 不涉及。 

        :param begin_time: The begin_time of this AlarmHistoryItemV2.
        :type begin_time: datetime
        """
        self._begin_time = begin_time

    @property
    def end_time(self):
        r"""Gets the end_time of this AlarmHistoryItemV2.

        **参数解释**： 结束时间，UTC时间 **取值范围**： 不涉及。 

        :return: The end_time of this AlarmHistoryItemV2.
        :rtype: datetime
        """
        return self._end_time

    @end_time.setter
    def end_time(self, end_time):
        r"""Sets the end_time of this AlarmHistoryItemV2.

        **参数解释**： 结束时间，UTC时间 **取值范围**： 不涉及。 

        :param end_time: The end_time of this AlarmHistoryItemV2.
        :type end_time: datetime
        """
        self._end_time = end_time

    @property
    def first_alarm_time(self):
        r"""Gets the first_alarm_time of this AlarmHistoryItemV2.

        **参数解释**： 第一次告警时间，UTC时间 **取值范围**： 不涉及。 

        :return: The first_alarm_time of this AlarmHistoryItemV2.
        :rtype: datetime
        """
        return self._first_alarm_time

    @first_alarm_time.setter
    def first_alarm_time(self, first_alarm_time):
        r"""Sets the first_alarm_time of this AlarmHistoryItemV2.

        **参数解释**： 第一次告警时间，UTC时间 **取值范围**： 不涉及。 

        :param first_alarm_time: The first_alarm_time of this AlarmHistoryItemV2.
        :type first_alarm_time: datetime
        """
        self._first_alarm_time = first_alarm_time

    @property
    def last_alarm_time(self):
        r"""Gets the last_alarm_time of this AlarmHistoryItemV2.

        **参数解释**： 最后一次告警时间，UTC时间。 **取值范围**： 不涉及。 

        :return: The last_alarm_time of this AlarmHistoryItemV2.
        :rtype: datetime
        """
        return self._last_alarm_time

    @last_alarm_time.setter
    def last_alarm_time(self, last_alarm_time):
        r"""Sets the last_alarm_time of this AlarmHistoryItemV2.

        **参数解释**： 最后一次告警时间，UTC时间。 **取值范围**： 不涉及。 

        :param last_alarm_time: The last_alarm_time of this AlarmHistoryItemV2.
        :type last_alarm_time: datetime
        """
        self._last_alarm_time = last_alarm_time

    @property
    def alarm_recovery_time(self):
        r"""Gets the alarm_recovery_time of this AlarmHistoryItemV2.

        **参数解释**： 告警恢复时间，UTC时间。 **取值范围**： 不涉及。 

        :return: The alarm_recovery_time of this AlarmHistoryItemV2.
        :rtype: datetime
        """
        return self._alarm_recovery_time

    @alarm_recovery_time.setter
    def alarm_recovery_time(self, alarm_recovery_time):
        r"""Sets the alarm_recovery_time of this AlarmHistoryItemV2.

        **参数解释**： 告警恢复时间，UTC时间。 **取值范围**： 不涉及。 

        :param alarm_recovery_time: The alarm_recovery_time of this AlarmHistoryItemV2.
        :type alarm_recovery_time: datetime
        """
        self._alarm_recovery_time = alarm_recovery_time

    @property
    def metric(self):
        r"""Gets the metric of this AlarmHistoryItemV2.

        :return: The metric of this AlarmHistoryItemV2.
        :rtype: :class:`huaweicloudsdkces.v2.AlarmHistoryItemV2Metric`
        """
        return self._metric

    @metric.setter
    def metric(self, metric):
        r"""Sets the metric of this AlarmHistoryItemV2.

        :param metric: The metric of this AlarmHistoryItemV2.
        :type metric: :class:`huaweicloudsdkces.v2.AlarmHistoryItemV2Metric`
        """
        self._metric = metric

    @property
    def condition(self):
        r"""Gets the condition of this AlarmHistoryItemV2.

        :return: The condition of this AlarmHistoryItemV2.
        :rtype: :class:`huaweicloudsdkces.v2.AlarmHistoryItemV2Condition`
        """
        return self._condition

    @condition.setter
    def condition(self, condition):
        r"""Sets the condition of this AlarmHistoryItemV2.

        :param condition: The condition of this AlarmHistoryItemV2.
        :type condition: :class:`huaweicloudsdkces.v2.AlarmHistoryItemV2Condition`
        """
        self._condition = condition

    @property
    def additional_info(self):
        r"""Gets the additional_info of this AlarmHistoryItemV2.

        :return: The additional_info of this AlarmHistoryItemV2.
        :rtype: :class:`huaweicloudsdkces.v2.AdditionalInfo`
        """
        return self._additional_info

    @additional_info.setter
    def additional_info(self, additional_info):
        r"""Sets the additional_info of this AlarmHistoryItemV2.

        :param additional_info: The additional_info of this AlarmHistoryItemV2.
        :type additional_info: :class:`huaweicloudsdkces.v2.AdditionalInfo`
        """
        self._additional_info = additional_info

    @property
    def alarm_actions(self):
        r"""Gets the alarm_actions of this AlarmHistoryItemV2.

        **参数解释**： 告警触发时，联系组/主题订阅的信息。结构如下： {     \"type\": \"notification\",     \"notification_list\": [         \"urn:smn:southchina:68438a86d98e427e907e0097b7e35d47:sd\"     ] } 

        :return: The alarm_actions of this AlarmHistoryItemV2.
        :rtype: list[:class:`huaweicloudsdkces.v2.AlarmHistoryItemV2AlarmActions`]
        """
        return self._alarm_actions

    @alarm_actions.setter
    def alarm_actions(self, alarm_actions):
        r"""Sets the alarm_actions of this AlarmHistoryItemV2.

        **参数解释**： 告警触发时，联系组/主题订阅的信息。结构如下： {     \"type\": \"notification\",     \"notification_list\": [         \"urn:smn:southchina:68438a86d98e427e907e0097b7e35d47:sd\"     ] } 

        :param alarm_actions: The alarm_actions of this AlarmHistoryItemV2.
        :type alarm_actions: list[:class:`huaweicloudsdkces.v2.AlarmHistoryItemV2AlarmActions`]
        """
        self._alarm_actions = alarm_actions

    @property
    def ok_actions(self):
        r"""Gets the ok_actions of this AlarmHistoryItemV2.

        **参数解释**： 告警恢复时，联系组/主题订阅的信息。结构如下： {     \"type\": \"notification\",     \"notification_list\": [         \"urn:smn:southchina:68438a86d98e427e907e0097b7e35d47:sd\"     ] } 

        :return: The ok_actions of this AlarmHistoryItemV2.
        :rtype: list[:class:`huaweicloudsdkces.v2.AlarmHistoryItemV2OkActions`]
        """
        return self._ok_actions

    @ok_actions.setter
    def ok_actions(self, ok_actions):
        r"""Sets the ok_actions of this AlarmHistoryItemV2.

        **参数解释**： 告警恢复时，联系组/主题订阅的信息。结构如下： {     \"type\": \"notification\",     \"notification_list\": [         \"urn:smn:southchina:68438a86d98e427e907e0097b7e35d47:sd\"     ] } 

        :param ok_actions: The ok_actions of this AlarmHistoryItemV2.
        :type ok_actions: list[:class:`huaweicloudsdkces.v2.AlarmHistoryItemV2OkActions`]
        """
        self._ok_actions = ok_actions

    @property
    def data_points(self):
        r"""Gets the data_points of this AlarmHistoryItemV2.

        **参数解释**： 计算出该条告警记录的资源监控数据上报时间和监控数值。 

        :return: The data_points of this AlarmHistoryItemV2.
        :rtype: list[:class:`huaweicloudsdkces.v2.DataPointInfo`]
        """
        return self._data_points

    @data_points.setter
    def data_points(self, data_points):
        r"""Sets the data_points of this AlarmHistoryItemV2.

        **参数解释**： 计算出该条告警记录的资源监控数据上报时间和监控数值。 

        :param data_points: The data_points of this AlarmHistoryItemV2.
        :type data_points: list[:class:`huaweicloudsdkces.v2.DataPointInfo`]
        """
        self._data_points = data_points

    @property
    def mask_status(self):
        r"""Gets the mask_status of this AlarmHistoryItemV2.

        **参数解释**： 告警屏蔽状态。 **取值范围**： - MASKED：已屏蔽 - UN_MASKED：未屏蔽 

        :return: The mask_status of this AlarmHistoryItemV2.
        :rtype: str
        """
        return self._mask_status

    @mask_status.setter
    def mask_status(self, mask_status):
        r"""Sets the mask_status of this AlarmHistoryItemV2.

        **参数解释**： 告警屏蔽状态。 **取值范围**： - MASKED：已屏蔽 - UN_MASKED：未屏蔽 

        :param mask_status: The mask_status of this AlarmHistoryItemV2.
        :type mask_status: str
        """
        self._mask_status = mask_status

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
        if not isinstance(other, AlarmHistoryItemV2):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
