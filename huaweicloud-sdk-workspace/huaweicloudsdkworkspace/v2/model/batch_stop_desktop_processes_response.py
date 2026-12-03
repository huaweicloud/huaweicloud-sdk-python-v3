# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BatchStopDesktopProcessesResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'total': 'int',
        'success_count': 'int',
        'fail_count': 'int',
        'results': 'list[BatchStopProcessResult]'
    }

    attribute_map = {
        'total': 'total',
        'success_count': 'success_count',
        'fail_count': 'fail_count',
        'results': 'results'
    }

    def __init__(self, total=None, success_count=None, fail_count=None, results=None):
        r"""BatchStopDesktopProcessesResponse

        The model defined in huaweicloud sdk

        :param total: 终止进程总数。
        :type total: int
        :param success_count: 终止成功数。
        :type success_count: int
        :param fail_count: 终止失败数。
        :type fail_count: int
        :param results: 终止进程结果列表。
        :type results: list[:class:`huaweicloudsdkworkspace.v2.BatchStopProcessResult`]
        """
        
        super().__init__()

        self._total = None
        self._success_count = None
        self._fail_count = None
        self._results = None
        self.discriminator = None

        if total is not None:
            self.total = total
        if success_count is not None:
            self.success_count = success_count
        if fail_count is not None:
            self.fail_count = fail_count
        if results is not None:
            self.results = results

    @property
    def total(self):
        r"""Gets the total of this BatchStopDesktopProcessesResponse.

        终止进程总数。

        :return: The total of this BatchStopDesktopProcessesResponse.
        :rtype: int
        """
        return self._total

    @total.setter
    def total(self, total):
        r"""Sets the total of this BatchStopDesktopProcessesResponse.

        终止进程总数。

        :param total: The total of this BatchStopDesktopProcessesResponse.
        :type total: int
        """
        self._total = total

    @property
    def success_count(self):
        r"""Gets the success_count of this BatchStopDesktopProcessesResponse.

        终止成功数。

        :return: The success_count of this BatchStopDesktopProcessesResponse.
        :rtype: int
        """
        return self._success_count

    @success_count.setter
    def success_count(self, success_count):
        r"""Sets the success_count of this BatchStopDesktopProcessesResponse.

        终止成功数。

        :param success_count: The success_count of this BatchStopDesktopProcessesResponse.
        :type success_count: int
        """
        self._success_count = success_count

    @property
    def fail_count(self):
        r"""Gets the fail_count of this BatchStopDesktopProcessesResponse.

        终止失败数。

        :return: The fail_count of this BatchStopDesktopProcessesResponse.
        :rtype: int
        """
        return self._fail_count

    @fail_count.setter
    def fail_count(self, fail_count):
        r"""Sets the fail_count of this BatchStopDesktopProcessesResponse.

        终止失败数。

        :param fail_count: The fail_count of this BatchStopDesktopProcessesResponse.
        :type fail_count: int
        """
        self._fail_count = fail_count

    @property
    def results(self):
        r"""Gets the results of this BatchStopDesktopProcessesResponse.

        终止进程结果列表。

        :return: The results of this BatchStopDesktopProcessesResponse.
        :rtype: list[:class:`huaweicloudsdkworkspace.v2.BatchStopProcessResult`]
        """
        return self._results

    @results.setter
    def results(self, results):
        r"""Sets the results of this BatchStopDesktopProcessesResponse.

        终止进程结果列表。

        :param results: The results of this BatchStopDesktopProcessesResponse.
        :type results: list[:class:`huaweicloudsdkworkspace.v2.BatchStopProcessResult`]
        """
        self._results = results

    def to_dict(self):
        import warnings
        warnings.warn("BatchStopDesktopProcessesResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, BatchStopDesktopProcessesResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
