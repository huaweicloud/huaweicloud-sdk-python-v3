# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BatchUpgradeInstancesResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'job_id': 'str',
        'records': 'list[BatchUpgradeErrorResponse]'
    }

    attribute_map = {
        'job_id': 'job_id',
        'records': 'records'
    }

    def __init__(self, job_id=None, records=None):
        r"""BatchUpgradeInstancesResponse

        The model defined in huaweicloud sdk

        :param job_id: 批量升级任务ID。
        :type job_id: str
        :param records: 下发失败的实例列表；成功的实例不会出现在 records 中。
        :type records: list[:class:`huaweicloudsdkrds.v3.BatchUpgradeErrorResponse`]
        """
        
        super().__init__()

        self._job_id = None
        self._records = None
        self.discriminator = None

        if job_id is not None:
            self.job_id = job_id
        if records is not None:
            self.records = records

    @property
    def job_id(self):
        r"""Gets the job_id of this BatchUpgradeInstancesResponse.

        批量升级任务ID。

        :return: The job_id of this BatchUpgradeInstancesResponse.
        :rtype: str
        """
        return self._job_id

    @job_id.setter
    def job_id(self, job_id):
        r"""Sets the job_id of this BatchUpgradeInstancesResponse.

        批量升级任务ID。

        :param job_id: The job_id of this BatchUpgradeInstancesResponse.
        :type job_id: str
        """
        self._job_id = job_id

    @property
    def records(self):
        r"""Gets the records of this BatchUpgradeInstancesResponse.

        下发失败的实例列表；成功的实例不会出现在 records 中。

        :return: The records of this BatchUpgradeInstancesResponse.
        :rtype: list[:class:`huaweicloudsdkrds.v3.BatchUpgradeErrorResponse`]
        """
        return self._records

    @records.setter
    def records(self, records):
        r"""Sets the records of this BatchUpgradeInstancesResponse.

        下发失败的实例列表；成功的实例不会出现在 records 中。

        :param records: The records of this BatchUpgradeInstancesResponse.
        :type records: list[:class:`huaweicloudsdkrds.v3.BatchUpgradeErrorResponse`]
        """
        self._records = records

    def to_dict(self):
        import warnings
        warnings.warn("BatchUpgradeInstancesResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, BatchUpgradeInstancesResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
