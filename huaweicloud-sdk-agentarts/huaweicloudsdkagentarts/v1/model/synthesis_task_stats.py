# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class SynthesisTaskStats:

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
        'success': 'int',
        'failed': 'int',
        'running': 'int',
        'pending': 'int',
        'sample_count': 'int',
        'generated_count': 'int',
        'progress': 'int'
    }

    attribute_map = {
        'total': 'total',
        'success': 'success',
        'failed': 'failed',
        'running': 'running',
        'pending': 'pending',
        'sample_count': 'sample_count',
        'generated_count': 'generated_count',
        'progress': 'progress'
    }

    def __init__(self, total=None, success=None, failed=None, running=None, pending=None, sample_count=None, generated_count=None, progress=None):
        r"""SynthesisTaskStats

        The model defined in huaweicloud sdk

        :param total: **参数解释：** 合成数据总条数。 **取值范围：** 0-10000。 
        :type total: int
        :param success: **参数解释：** 合成数据success状态总条数。 **取值范围：** 0-10000。 
        :type success: int
        :param failed: **参数解释：** 合成数据failed状态总条数。 **取值范围：** 0-10000。 
        :type failed: int
        :param running: **参数解释：** 合成数据running状态总条数。 **取值范围：** 0-10000。 
        :type running: int
        :param pending: **参数解释：** 合成数据pending状态总条数。 **取值范围：** 0-10000。 
        :type pending: int
        :param sample_count: **参数解释：** 预设需要生成的总样本数量。 **取值范围：** 1-500。 
        :type sample_count: int
        :param generated_count: **参数解释：** 截至当前已生成的有效样本数。 **取值范围：** 0-500。 
        :type generated_count: int
        :param progress: **参数解释：** 任务执行的百分比进度。 **取值范围：** 0%到100%。 
        :type progress: int
        """
        
        

        self._total = None
        self._success = None
        self._failed = None
        self._running = None
        self._pending = None
        self._sample_count = None
        self._generated_count = None
        self._progress = None
        self.discriminator = None

        if total is not None:
            self.total = total
        if success is not None:
            self.success = success
        if failed is not None:
            self.failed = failed
        if running is not None:
            self.running = running
        if pending is not None:
            self.pending = pending
        if sample_count is not None:
            self.sample_count = sample_count
        if generated_count is not None:
            self.generated_count = generated_count
        if progress is not None:
            self.progress = progress

    @property
    def total(self):
        r"""Gets the total of this SynthesisTaskStats.

        **参数解释：** 合成数据总条数。 **取值范围：** 0-10000。 

        :return: The total of this SynthesisTaskStats.
        :rtype: int
        """
        return self._total

    @total.setter
    def total(self, total):
        r"""Sets the total of this SynthesisTaskStats.

        **参数解释：** 合成数据总条数。 **取值范围：** 0-10000。 

        :param total: The total of this SynthesisTaskStats.
        :type total: int
        """
        self._total = total

    @property
    def success(self):
        r"""Gets the success of this SynthesisTaskStats.

        **参数解释：** 合成数据success状态总条数。 **取值范围：** 0-10000。 

        :return: The success of this SynthesisTaskStats.
        :rtype: int
        """
        return self._success

    @success.setter
    def success(self, success):
        r"""Sets the success of this SynthesisTaskStats.

        **参数解释：** 合成数据success状态总条数。 **取值范围：** 0-10000。 

        :param success: The success of this SynthesisTaskStats.
        :type success: int
        """
        self._success = success

    @property
    def failed(self):
        r"""Gets the failed of this SynthesisTaskStats.

        **参数解释：** 合成数据failed状态总条数。 **取值范围：** 0-10000。 

        :return: The failed of this SynthesisTaskStats.
        :rtype: int
        """
        return self._failed

    @failed.setter
    def failed(self, failed):
        r"""Sets the failed of this SynthesisTaskStats.

        **参数解释：** 合成数据failed状态总条数。 **取值范围：** 0-10000。 

        :param failed: The failed of this SynthesisTaskStats.
        :type failed: int
        """
        self._failed = failed

    @property
    def running(self):
        r"""Gets the running of this SynthesisTaskStats.

        **参数解释：** 合成数据running状态总条数。 **取值范围：** 0-10000。 

        :return: The running of this SynthesisTaskStats.
        :rtype: int
        """
        return self._running

    @running.setter
    def running(self, running):
        r"""Sets the running of this SynthesisTaskStats.

        **参数解释：** 合成数据running状态总条数。 **取值范围：** 0-10000。 

        :param running: The running of this SynthesisTaskStats.
        :type running: int
        """
        self._running = running

    @property
    def pending(self):
        r"""Gets the pending of this SynthesisTaskStats.

        **参数解释：** 合成数据pending状态总条数。 **取值范围：** 0-10000。 

        :return: The pending of this SynthesisTaskStats.
        :rtype: int
        """
        return self._pending

    @pending.setter
    def pending(self, pending):
        r"""Sets the pending of this SynthesisTaskStats.

        **参数解释：** 合成数据pending状态总条数。 **取值范围：** 0-10000。 

        :param pending: The pending of this SynthesisTaskStats.
        :type pending: int
        """
        self._pending = pending

    @property
    def sample_count(self):
        r"""Gets the sample_count of this SynthesisTaskStats.

        **参数解释：** 预设需要生成的总样本数量。 **取值范围：** 1-500。 

        :return: The sample_count of this SynthesisTaskStats.
        :rtype: int
        """
        return self._sample_count

    @sample_count.setter
    def sample_count(self, sample_count):
        r"""Sets the sample_count of this SynthesisTaskStats.

        **参数解释：** 预设需要生成的总样本数量。 **取值范围：** 1-500。 

        :param sample_count: The sample_count of this SynthesisTaskStats.
        :type sample_count: int
        """
        self._sample_count = sample_count

    @property
    def generated_count(self):
        r"""Gets the generated_count of this SynthesisTaskStats.

        **参数解释：** 截至当前已生成的有效样本数。 **取值范围：** 0-500。 

        :return: The generated_count of this SynthesisTaskStats.
        :rtype: int
        """
        return self._generated_count

    @generated_count.setter
    def generated_count(self, generated_count):
        r"""Sets the generated_count of this SynthesisTaskStats.

        **参数解释：** 截至当前已生成的有效样本数。 **取值范围：** 0-500。 

        :param generated_count: The generated_count of this SynthesisTaskStats.
        :type generated_count: int
        """
        self._generated_count = generated_count

    @property
    def progress(self):
        r"""Gets the progress of this SynthesisTaskStats.

        **参数解释：** 任务执行的百分比进度。 **取值范围：** 0%到100%。 

        :return: The progress of this SynthesisTaskStats.
        :rtype: int
        """
        return self._progress

    @progress.setter
    def progress(self, progress):
        r"""Sets the progress of this SynthesisTaskStats.

        **参数解释：** 任务执行的百分比进度。 **取值范围：** 0%到100%。 

        :param progress: The progress of this SynthesisTaskStats.
        :type progress: int
        """
        self._progress = progress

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
        if not isinstance(other, SynthesisTaskStats):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
