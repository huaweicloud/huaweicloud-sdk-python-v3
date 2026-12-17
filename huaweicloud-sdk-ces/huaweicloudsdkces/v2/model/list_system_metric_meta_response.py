# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListSystemMetricMetaResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'system_metrics': 'list[MetricItem]',
        'count': 'int'
    }

    attribute_map = {
        'system_metrics': 'system_metrics',
        'count': 'count'
    }

    def __init__(self, system_metrics=None, count=None):
        r"""ListSystemMetricMetaResponse

        The model defined in huaweicloud sdk

        :param system_metrics: **参数解释**： 云服务指标列表条目，包含云服务指标的详细信息。 
        :type system_metrics: list[:class:`huaweicloudsdkces.v2.MetricItem`]
        :param count: **参数解释**： 记录总数。 
        :type count: int
        """
        
        super().__init__()

        self._system_metrics = None
        self._count = None
        self.discriminator = None

        if system_metrics is not None:
            self.system_metrics = system_metrics
        if count is not None:
            self.count = count

    @property
    def system_metrics(self):
        r"""Gets the system_metrics of this ListSystemMetricMetaResponse.

        **参数解释**： 云服务指标列表条目，包含云服务指标的详细信息。 

        :return: The system_metrics of this ListSystemMetricMetaResponse.
        :rtype: list[:class:`huaweicloudsdkces.v2.MetricItem`]
        """
        return self._system_metrics

    @system_metrics.setter
    def system_metrics(self, system_metrics):
        r"""Sets the system_metrics of this ListSystemMetricMetaResponse.

        **参数解释**： 云服务指标列表条目，包含云服务指标的详细信息。 

        :param system_metrics: The system_metrics of this ListSystemMetricMetaResponse.
        :type system_metrics: list[:class:`huaweicloudsdkces.v2.MetricItem`]
        """
        self._system_metrics = system_metrics

    @property
    def count(self):
        r"""Gets the count of this ListSystemMetricMetaResponse.

        **参数解释**： 记录总数。 

        :return: The count of this ListSystemMetricMetaResponse.
        :rtype: int
        """
        return self._count

    @count.setter
    def count(self, count):
        r"""Sets the count of this ListSystemMetricMetaResponse.

        **参数解释**： 记录总数。 

        :param count: The count of this ListSystemMetricMetaResponse.
        :type count: int
        """
        self._count = count

    def to_dict(self):
        import warnings
        warnings.warn("ListSystemMetricMetaResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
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
        if not isinstance(other, ListSystemMetricMetaResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
