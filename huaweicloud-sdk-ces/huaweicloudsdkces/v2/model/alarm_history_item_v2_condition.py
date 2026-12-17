# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class AlarmHistoryItemV2Condition:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'period': 'int',
        'filter': 'str',
        'comparison_operator': 'str',
        'value': 'float',
        'unit': 'str',
        'selected_unit': 'str',
        'count': 'int',
        'suppress_duration': 'int'
    }

    attribute_map = {
        'period': 'period',
        'filter': 'filter',
        'comparison_operator': 'comparison_operator',
        'value': 'value',
        'unit': 'unit',
        'selected_unit': 'selected_unit',
        'count': 'count',
        'suppress_duration': 'suppress_duration'
    }

    def __init__(self, period=None, filter=None, comparison_operator=None, value=None, unit=None, selected_unit=None, count=None, suppress_duration=None):
        r"""AlarmHistoryItemV2Condition

        The model defined in huaweicloud sdk

        :param period: **参数解释**： 监控数据的[聚合粒度](tag:hk,hws_eu,ax,cmcc,ctc,dt,dt_test,hcso_dt,fcs,fcs_vm,mix,g42,hk_g42,hk_sbc,hk_tm,hk_vdf,hws_ocb,ocb,sbc,srg)[[聚合粒度](https://support.huaweicloud.com/ces_faq/ces_faq_0009.html)](tag:hws)。  **取值范围**： - 0：是默认值，例如事件类告警该字段就用0即可。 - 1：代表指标的原始周期，比如RDS监控指标原始周期是60s，表示该RDS指标按60s周期为一个数据点参与告警计算。 - 300：代表指标按5分钟聚合周期为一个数据点参与告警计算。 - 1200：代表指标按20分钟聚合周期为一个数据点参与告警计算。 - 3600：代表指标按60分钟聚合周期为一个数据点参与告警计算。 - 14400：代表指标按4小时聚合周期为一个数据点参与告警计算。 - 86400：代表指标按1天聚合周期为一个数据点参与告警计算。 
        :type period: int
        :param filter: **参数解释**： 聚合方式。 **取值范围**： - average：平均值 - variance：方差 - min：最小值 - max：最大值 - sum：求和 
        :type filter: str
        :param comparison_operator: **参数解释**： 阈值符号。 **取值范围**： - \\&gt;：大于 - &lt;：小于 - \\&gt;&#x3D;：大于等于 - &lt;&#x3D;：小于等于 - &#x3D;：等于 - !&#x3D;：不等于 - cycle_decrease：环比下降 - cycle_increase：环比上升 - cycle_wave：环比波动 
        :type comparison_operator: str
        :param value: **参数解释**： 告警阈值。具体阈值取值范围请参见附录中各服务监控指标中取值范围，您可以直接从[[支持监控的服务列表](https://support.huaweicloud.com/api-ces/ces_03_0059.html)](tag:hc)[[支持监控的服务列表](https://support.huaweicloud.com/intl/zh-cn/api-ces/ces_03_0059.html)](tag:hk)[[支持监控的服务列表](https://support.huaweicloud.com/eu/en-us/api-ces/ces_03_0059.html)](tag:hws_eu)[[支持监控的服务列表](ces_03_0059.xml)](tag:ax,cmcc,ctc,dt,dt_test,hcso_dt,fcs,fcs_vm,mix,g42,hk_g42,hk_sbc,hk_tm,hk_vdf,hws_ocb,ocb,sbc,srg)页面导航至相应文档。 **取值范围**： 最小值为-1.7976931348623157e+108，最大值为1.7976931348623157e+108。 
        :type value: float
        :param unit: **参数解释**： 数据的单位。 **取值范围**： 字符串长度最大为32。 
        :type unit: str
        :param selected_unit: **参数解释**： 用户在页面中选择的指标单位， 用于后续指标数据回显和计算。字符串最大长度为64。    **约束限制**： 不涉及。 **取值范围**： 长度为0到64个字符。        **默认取值**： 不涉及。 
        :type selected_unit: str
        :param count: **参数解释**： 告警连续触发次数。 **取值范围**： 1到180之间整数。 
        :type count: int
        :param suppress_duration: **参数解释**： 告警抑制时间（告警周期），单位为秒，对应页面上创建告警规则时告警策略最后一个字段，该字段主要为解决告警频繁的问题。 **取值范围**： - 0：对于指标类告警，0代表告警一次，对于事件类告警，在立即触发场景中，0代表不抑制；在累计触发场景，0代表只告警一次。 - 300：代表满足告警触发条件后每5分钟告警一次。 - 600：代表满足告警触发条件后每10分钟告警一次。 - 900：代表满足告警触发条件后每15分钟告警一次。 - 1800：代表满足告警触发条件后每30分钟告警一次。 - 3600：代表满足告警触发条件后每60分钟告警一次。 - 10800：代表满足告警触发条件后每3小时告警一次。 - 21600：代表满足告警触发条件后每6小时告警一次。 - 43200：代表满足告警触发条件后每12小时告警一次。 - 86400：代表满足告警触发条件后每一天告警一次。 
        :type suppress_duration: int
        """
        
        

        self._period = None
        self._filter = None
        self._comparison_operator = None
        self._value = None
        self._unit = None
        self._selected_unit = None
        self._count = None
        self._suppress_duration = None
        self.discriminator = None

        if period is not None:
            self.period = period
        if filter is not None:
            self.filter = filter
        if comparison_operator is not None:
            self.comparison_operator = comparison_operator
        if value is not None:
            self.value = value
        if unit is not None:
            self.unit = unit
        if selected_unit is not None:
            self.selected_unit = selected_unit
        if count is not None:
            self.count = count
        if suppress_duration is not None:
            self.suppress_duration = suppress_duration

    @property
    def period(self):
        r"""Gets the period of this AlarmHistoryItemV2Condition.

        **参数解释**： 监控数据的[聚合粒度](tag:hk,hws_eu,ax,cmcc,ctc,dt,dt_test,hcso_dt,fcs,fcs_vm,mix,g42,hk_g42,hk_sbc,hk_tm,hk_vdf,hws_ocb,ocb,sbc,srg)[[聚合粒度](https://support.huaweicloud.com/ces_faq/ces_faq_0009.html)](tag:hws)。  **取值范围**： - 0：是默认值，例如事件类告警该字段就用0即可。 - 1：代表指标的原始周期，比如RDS监控指标原始周期是60s，表示该RDS指标按60s周期为一个数据点参与告警计算。 - 300：代表指标按5分钟聚合周期为一个数据点参与告警计算。 - 1200：代表指标按20分钟聚合周期为一个数据点参与告警计算。 - 3600：代表指标按60分钟聚合周期为一个数据点参与告警计算。 - 14400：代表指标按4小时聚合周期为一个数据点参与告警计算。 - 86400：代表指标按1天聚合周期为一个数据点参与告警计算。 

        :return: The period of this AlarmHistoryItemV2Condition.
        :rtype: int
        """
        return self._period

    @period.setter
    def period(self, period):
        r"""Sets the period of this AlarmHistoryItemV2Condition.

        **参数解释**： 监控数据的[聚合粒度](tag:hk,hws_eu,ax,cmcc,ctc,dt,dt_test,hcso_dt,fcs,fcs_vm,mix,g42,hk_g42,hk_sbc,hk_tm,hk_vdf,hws_ocb,ocb,sbc,srg)[[聚合粒度](https://support.huaweicloud.com/ces_faq/ces_faq_0009.html)](tag:hws)。  **取值范围**： - 0：是默认值，例如事件类告警该字段就用0即可。 - 1：代表指标的原始周期，比如RDS监控指标原始周期是60s，表示该RDS指标按60s周期为一个数据点参与告警计算。 - 300：代表指标按5分钟聚合周期为一个数据点参与告警计算。 - 1200：代表指标按20分钟聚合周期为一个数据点参与告警计算。 - 3600：代表指标按60分钟聚合周期为一个数据点参与告警计算。 - 14400：代表指标按4小时聚合周期为一个数据点参与告警计算。 - 86400：代表指标按1天聚合周期为一个数据点参与告警计算。 

        :param period: The period of this AlarmHistoryItemV2Condition.
        :type period: int
        """
        self._period = period

    @property
    def filter(self):
        r"""Gets the filter of this AlarmHistoryItemV2Condition.

        **参数解释**： 聚合方式。 **取值范围**： - average：平均值 - variance：方差 - min：最小值 - max：最大值 - sum：求和 

        :return: The filter of this AlarmHistoryItemV2Condition.
        :rtype: str
        """
        return self._filter

    @filter.setter
    def filter(self, filter):
        r"""Sets the filter of this AlarmHistoryItemV2Condition.

        **参数解释**： 聚合方式。 **取值范围**： - average：平均值 - variance：方差 - min：最小值 - max：最大值 - sum：求和 

        :param filter: The filter of this AlarmHistoryItemV2Condition.
        :type filter: str
        """
        self._filter = filter

    @property
    def comparison_operator(self):
        r"""Gets the comparison_operator of this AlarmHistoryItemV2Condition.

        **参数解释**： 阈值符号。 **取值范围**： - \\>：大于 - <：小于 - \\>=：大于等于 - <=：小于等于 - =：等于 - !=：不等于 - cycle_decrease：环比下降 - cycle_increase：环比上升 - cycle_wave：环比波动 

        :return: The comparison_operator of this AlarmHistoryItemV2Condition.
        :rtype: str
        """
        return self._comparison_operator

    @comparison_operator.setter
    def comparison_operator(self, comparison_operator):
        r"""Sets the comparison_operator of this AlarmHistoryItemV2Condition.

        **参数解释**： 阈值符号。 **取值范围**： - \\>：大于 - <：小于 - \\>=：大于等于 - <=：小于等于 - =：等于 - !=：不等于 - cycle_decrease：环比下降 - cycle_increase：环比上升 - cycle_wave：环比波动 

        :param comparison_operator: The comparison_operator of this AlarmHistoryItemV2Condition.
        :type comparison_operator: str
        """
        self._comparison_operator = comparison_operator

    @property
    def value(self):
        r"""Gets the value of this AlarmHistoryItemV2Condition.

        **参数解释**： 告警阈值。具体阈值取值范围请参见附录中各服务监控指标中取值范围，您可以直接从[[支持监控的服务列表](https://support.huaweicloud.com/api-ces/ces_03_0059.html)](tag:hc)[[支持监控的服务列表](https://support.huaweicloud.com/intl/zh-cn/api-ces/ces_03_0059.html)](tag:hk)[[支持监控的服务列表](https://support.huaweicloud.com/eu/en-us/api-ces/ces_03_0059.html)](tag:hws_eu)[[支持监控的服务列表](ces_03_0059.xml)](tag:ax,cmcc,ctc,dt,dt_test,hcso_dt,fcs,fcs_vm,mix,g42,hk_g42,hk_sbc,hk_tm,hk_vdf,hws_ocb,ocb,sbc,srg)页面导航至相应文档。 **取值范围**： 最小值为-1.7976931348623157e+108，最大值为1.7976931348623157e+108。 

        :return: The value of this AlarmHistoryItemV2Condition.
        :rtype: float
        """
        return self._value

    @value.setter
    def value(self, value):
        r"""Sets the value of this AlarmHistoryItemV2Condition.

        **参数解释**： 告警阈值。具体阈值取值范围请参见附录中各服务监控指标中取值范围，您可以直接从[[支持监控的服务列表](https://support.huaweicloud.com/api-ces/ces_03_0059.html)](tag:hc)[[支持监控的服务列表](https://support.huaweicloud.com/intl/zh-cn/api-ces/ces_03_0059.html)](tag:hk)[[支持监控的服务列表](https://support.huaweicloud.com/eu/en-us/api-ces/ces_03_0059.html)](tag:hws_eu)[[支持监控的服务列表](ces_03_0059.xml)](tag:ax,cmcc,ctc,dt,dt_test,hcso_dt,fcs,fcs_vm,mix,g42,hk_g42,hk_sbc,hk_tm,hk_vdf,hws_ocb,ocb,sbc,srg)页面导航至相应文档。 **取值范围**： 最小值为-1.7976931348623157e+108，最大值为1.7976931348623157e+108。 

        :param value: The value of this AlarmHistoryItemV2Condition.
        :type value: float
        """
        self._value = value

    @property
    def unit(self):
        r"""Gets the unit of this AlarmHistoryItemV2Condition.

        **参数解释**： 数据的单位。 **取值范围**： 字符串长度最大为32。 

        :return: The unit of this AlarmHistoryItemV2Condition.
        :rtype: str
        """
        return self._unit

    @unit.setter
    def unit(self, unit):
        r"""Sets the unit of this AlarmHistoryItemV2Condition.

        **参数解释**： 数据的单位。 **取值范围**： 字符串长度最大为32。 

        :param unit: The unit of this AlarmHistoryItemV2Condition.
        :type unit: str
        """
        self._unit = unit

    @property
    def selected_unit(self):
        r"""Gets the selected_unit of this AlarmHistoryItemV2Condition.

        **参数解释**： 用户在页面中选择的指标单位， 用于后续指标数据回显和计算。字符串最大长度为64。    **约束限制**： 不涉及。 **取值范围**： 长度为0到64个字符。        **默认取值**： 不涉及。 

        :return: The selected_unit of this AlarmHistoryItemV2Condition.
        :rtype: str
        """
        return self._selected_unit

    @selected_unit.setter
    def selected_unit(self, selected_unit):
        r"""Sets the selected_unit of this AlarmHistoryItemV2Condition.

        **参数解释**： 用户在页面中选择的指标单位， 用于后续指标数据回显和计算。字符串最大长度为64。    **约束限制**： 不涉及。 **取值范围**： 长度为0到64个字符。        **默认取值**： 不涉及。 

        :param selected_unit: The selected_unit of this AlarmHistoryItemV2Condition.
        :type selected_unit: str
        """
        self._selected_unit = selected_unit

    @property
    def count(self):
        r"""Gets the count of this AlarmHistoryItemV2Condition.

        **参数解释**： 告警连续触发次数。 **取值范围**： 1到180之间整数。 

        :return: The count of this AlarmHistoryItemV2Condition.
        :rtype: int
        """
        return self._count

    @count.setter
    def count(self, count):
        r"""Sets the count of this AlarmHistoryItemV2Condition.

        **参数解释**： 告警连续触发次数。 **取值范围**： 1到180之间整数。 

        :param count: The count of this AlarmHistoryItemV2Condition.
        :type count: int
        """
        self._count = count

    @property
    def suppress_duration(self):
        r"""Gets the suppress_duration of this AlarmHistoryItemV2Condition.

        **参数解释**： 告警抑制时间（告警周期），单位为秒，对应页面上创建告警规则时告警策略最后一个字段，该字段主要为解决告警频繁的问题。 **取值范围**： - 0：对于指标类告警，0代表告警一次，对于事件类告警，在立即触发场景中，0代表不抑制；在累计触发场景，0代表只告警一次。 - 300：代表满足告警触发条件后每5分钟告警一次。 - 600：代表满足告警触发条件后每10分钟告警一次。 - 900：代表满足告警触发条件后每15分钟告警一次。 - 1800：代表满足告警触发条件后每30分钟告警一次。 - 3600：代表满足告警触发条件后每60分钟告警一次。 - 10800：代表满足告警触发条件后每3小时告警一次。 - 21600：代表满足告警触发条件后每6小时告警一次。 - 43200：代表满足告警触发条件后每12小时告警一次。 - 86400：代表满足告警触发条件后每一天告警一次。 

        :return: The suppress_duration of this AlarmHistoryItemV2Condition.
        :rtype: int
        """
        return self._suppress_duration

    @suppress_duration.setter
    def suppress_duration(self, suppress_duration):
        r"""Sets the suppress_duration of this AlarmHistoryItemV2Condition.

        **参数解释**： 告警抑制时间（告警周期），单位为秒，对应页面上创建告警规则时告警策略最后一个字段，该字段主要为解决告警频繁的问题。 **取值范围**： - 0：对于指标类告警，0代表告警一次，对于事件类告警，在立即触发场景中，0代表不抑制；在累计触发场景，0代表只告警一次。 - 300：代表满足告警触发条件后每5分钟告警一次。 - 600：代表满足告警触发条件后每10分钟告警一次。 - 900：代表满足告警触发条件后每15分钟告警一次。 - 1800：代表满足告警触发条件后每30分钟告警一次。 - 3600：代表满足告警触发条件后每60分钟告警一次。 - 10800：代表满足告警触发条件后每3小时告警一次。 - 21600：代表满足告警触发条件后每6小时告警一次。 - 43200：代表满足告警触发条件后每12小时告警一次。 - 86400：代表满足告警触发条件后每一天告警一次。 

        :param suppress_duration: The suppress_duration of this AlarmHistoryItemV2Condition.
        :type suppress_duration: int
        """
        self._suppress_duration = suppress_duration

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
        if not isinstance(other, AlarmHistoryItemV2Condition):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
