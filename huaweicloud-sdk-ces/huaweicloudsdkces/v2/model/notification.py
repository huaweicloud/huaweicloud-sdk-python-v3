# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class Notification:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'type': 'str',
        'notification_list': 'list[str]'
    }

    attribute_map = {
        'type': 'type',
        'notification_list': 'notification_list'
    }

    def __init__(self, type=None, notification_list=None):
        r"""Notification

        The model defined in huaweicloud sdk

        :param type: **参数解释**： 通知类型。 **约束限制**： 不涉及。 **取值范围**： - notification：联系组或主题订阅。 - contact：云账号联系人。 - contactGroup：（**已废弃**）通知组。 - autoscaling：AS通知，只在AS中使用。 - groupwatch：**已废弃**，不推荐使用。 - ecsRecovery：**已废弃**，不推荐使用。 - iecAction：**已废弃**，不推荐使用。 **默认取值**： 不涉及。 
        :type type: str
        :param notification_list: **参数解释**： 告警状态发生变化时，被通知对象的列表。topicUrn可从SMN获取，具体操作请参《消息通知服务API参考》中[查询主题列表](tag:hc,hk,hws_eu,ax,cmcc,ctc,fcs,fcs_vm,mix,g42,hk_g42,hk_sbc,hk_tm,hk_vdf,hws_ocb,ocb,sbc,srg)[[查询主题列表](https://support.huaweicloud.com/api-smn/smn_api_51004.html)](tag:hc)[[查询主题列表](https://support.huaweicloud.com/intl/zh-cn/api-smn/smn_api_51004.html)](tag:hk)[[查询主题列表](https://support.huaweicloud.com/eu/api-smn/smn_api_51004.html)](tag:hws_eu)[[查询主题列表](https://docs.otc.t-systems.com/api/smn/en-us_topic_0036016755.html)](tag:hws_eu)[[查询主题列表](https://docs.otc.t-systems.com/simple-message-notification/api-ref/apis/topic_operations/querying_topics.html#en-us-topic-0036016755)](tag:dt,dt_test)章节。  **约束限制**： 最多包含20个通知对象，最少可以为0个。 - 若notification_enabled为true，对应的alarm_notifications、ok_notifications至少有一个不能为空。 
        :type notification_list: list[str]
        """
        
        

        self._type = None
        self._notification_list = None
        self.discriminator = None

        self.type = type
        self.notification_list = notification_list

    @property
    def type(self):
        r"""Gets the type of this Notification.

        **参数解释**： 通知类型。 **约束限制**： 不涉及。 **取值范围**： - notification：联系组或主题订阅。 - contact：云账号联系人。 - contactGroup：（**已废弃**）通知组。 - autoscaling：AS通知，只在AS中使用。 - groupwatch：**已废弃**，不推荐使用。 - ecsRecovery：**已废弃**，不推荐使用。 - iecAction：**已废弃**，不推荐使用。 **默认取值**： 不涉及。 

        :return: The type of this Notification.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this Notification.

        **参数解释**： 通知类型。 **约束限制**： 不涉及。 **取值范围**： - notification：联系组或主题订阅。 - contact：云账号联系人。 - contactGroup：（**已废弃**）通知组。 - autoscaling：AS通知，只在AS中使用。 - groupwatch：**已废弃**，不推荐使用。 - ecsRecovery：**已废弃**，不推荐使用。 - iecAction：**已废弃**，不推荐使用。 **默认取值**： 不涉及。 

        :param type: The type of this Notification.
        :type type: str
        """
        self._type = type

    @property
    def notification_list(self):
        r"""Gets the notification_list of this Notification.

        **参数解释**： 告警状态发生变化时，被通知对象的列表。topicUrn可从SMN获取，具体操作请参《消息通知服务API参考》中[查询主题列表](tag:hc,hk,hws_eu,ax,cmcc,ctc,fcs,fcs_vm,mix,g42,hk_g42,hk_sbc,hk_tm,hk_vdf,hws_ocb,ocb,sbc,srg)[[查询主题列表](https://support.huaweicloud.com/api-smn/smn_api_51004.html)](tag:hc)[[查询主题列表](https://support.huaweicloud.com/intl/zh-cn/api-smn/smn_api_51004.html)](tag:hk)[[查询主题列表](https://support.huaweicloud.com/eu/api-smn/smn_api_51004.html)](tag:hws_eu)[[查询主题列表](https://docs.otc.t-systems.com/api/smn/en-us_topic_0036016755.html)](tag:hws_eu)[[查询主题列表](https://docs.otc.t-systems.com/simple-message-notification/api-ref/apis/topic_operations/querying_topics.html#en-us-topic-0036016755)](tag:dt,dt_test)章节。  **约束限制**： 最多包含20个通知对象，最少可以为0个。 - 若notification_enabled为true，对应的alarm_notifications、ok_notifications至少有一个不能为空。 

        :return: The notification_list of this Notification.
        :rtype: list[str]
        """
        return self._notification_list

    @notification_list.setter
    def notification_list(self, notification_list):
        r"""Sets the notification_list of this Notification.

        **参数解释**： 告警状态发生变化时，被通知对象的列表。topicUrn可从SMN获取，具体操作请参《消息通知服务API参考》中[查询主题列表](tag:hc,hk,hws_eu,ax,cmcc,ctc,fcs,fcs_vm,mix,g42,hk_g42,hk_sbc,hk_tm,hk_vdf,hws_ocb,ocb,sbc,srg)[[查询主题列表](https://support.huaweicloud.com/api-smn/smn_api_51004.html)](tag:hc)[[查询主题列表](https://support.huaweicloud.com/intl/zh-cn/api-smn/smn_api_51004.html)](tag:hk)[[查询主题列表](https://support.huaweicloud.com/eu/api-smn/smn_api_51004.html)](tag:hws_eu)[[查询主题列表](https://docs.otc.t-systems.com/api/smn/en-us_topic_0036016755.html)](tag:hws_eu)[[查询主题列表](https://docs.otc.t-systems.com/simple-message-notification/api-ref/apis/topic_operations/querying_topics.html#en-us-topic-0036016755)](tag:dt,dt_test)章节。  **约束限制**： 最多包含20个通知对象，最少可以为0个。 - 若notification_enabled为true，对应的alarm_notifications、ok_notifications至少有一个不能为空。 

        :param notification_list: The notification_list of this Notification.
        :type notification_list: list[str]
        """
        self._notification_list = notification_list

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
        if not isinstance(other, Notification):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
