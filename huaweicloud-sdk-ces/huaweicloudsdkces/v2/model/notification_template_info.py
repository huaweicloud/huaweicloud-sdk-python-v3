# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NotificationTemplateInfo:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'metric_template_info': 'list[NotificationTemplate]'
    }

    attribute_map = {
        'metric_template_info': 'metric_template_info'
    }

    def __init__(self, metric_template_info=None):
        r"""NotificationTemplateInfo

        The model defined in huaweicloud sdk

        :param metric_template_info: **参数解释**： 指标类型通知内容模板信息。 **约束限制**： 列表对象数量为0到8。 
        :type metric_template_info: list[:class:`huaweicloudsdkces.v2.NotificationTemplate`]
        """
        
        

        self._metric_template_info = None
        self.discriminator = None

        self.metric_template_info = metric_template_info

    @property
    def metric_template_info(self):
        r"""Gets the metric_template_info of this NotificationTemplateInfo.

        **参数解释**： 指标类型通知内容模板信息。 **约束限制**： 列表对象数量为0到8。 

        :return: The metric_template_info of this NotificationTemplateInfo.
        :rtype: list[:class:`huaweicloudsdkces.v2.NotificationTemplate`]
        """
        return self._metric_template_info

    @metric_template_info.setter
    def metric_template_info(self, metric_template_info):
        r"""Sets the metric_template_info of this NotificationTemplateInfo.

        **参数解释**： 指标类型通知内容模板信息。 **约束限制**： 列表对象数量为0到8。 

        :param metric_template_info: The metric_template_info of this NotificationTemplateInfo.
        :type metric_template_info: list[:class:`huaweicloudsdkces.v2.NotificationTemplate`]
        """
        self._metric_template_info = metric_template_info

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
        if not isinstance(other, NotificationTemplateInfo):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
